import express from 'express';
import { createProduct, getProductById, getProducts } from '../controllers/productController.js';

const router = express.Router();

router.get('/', getProducts);
router.get('/:id', getProductById);

// Optional seeding/admin endpoint for initial setup.
router.post('/', createProduct);

export default router;
