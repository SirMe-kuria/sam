import Order from '../models/Order.js';
import Product from '../models/Product.js';

const calculateTotals = (items) => {
  const subtotal = items.reduce((sum, item) => sum + item.unitPrice * item.quantity, 0);
  const deliveryFee = subtotal >= 45 ? 0 : 4.99;
  return {
    subtotal,
    deliveryFee,
    totalAmount: subtotal + deliveryFee
  };
};

export const createOrder = async (req, res) => {
  try {
    const { user, items = [], isSubscription = false, subscriptionFrequency = 'none', customerGoal = 'none', shippingAddress } = req.body;

    if (!items.length) {
      return res.status(400).json({ message: 'Order must contain at least one item' });
    }

    const productIds = items.map((item) => item.product);
    const products = await Product.find({ _id: { $in: productIds } });

    if (products.length !== productIds.length) {
      return res.status(400).json({ message: 'One or more products are invalid' });
    }

    const productMap = new Map(products.map((product) => [String(product._id), product]));

    const normalizedItems = [];

    for (const item of items) {
      const product = productMap.get(String(item.product));

      if (product.stock < item.quantity) {
        return res.status(400).json({ message: `${product.name} is out of stock for requested quantity` });
      }

      normalizedItems.push({
        product: product._id,
        quantity: item.quantity,
        unitPrice: product.price
      });
    }

    const totals = calculateTotals(normalizedItems);

    const order = await Order.create({
      user,
      items: normalizedItems,
      ...totals,
      isSubscription,
      subscriptionFrequency,
      customerGoal,
      shippingAddress
    });

    await Promise.all(
      normalizedItems.map(({ product, quantity }) =>
        Product.findByIdAndUpdate(product, {
          $inc: { stock: -quantity }
        })
      )
    );

    return res.status(201).json(order);
  } catch (error) {
    return res.status(400).json({ message: 'Failed to create order', error: error.message });
  }
};

export const getOrders = async (req, res) => {
  try {
    const orders = await Order.find()
      .populate('user', 'name email goal')
      .populate('items.product', 'name category imageUrl')
      .sort({ createdAt: -1 });

    return res.status(200).json(orders);
  } catch (error) {
    return res.status(500).json({ message: 'Failed to fetch orders', error: error.message });
  }
};
