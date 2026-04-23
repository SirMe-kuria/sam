import mongoose from 'mongoose';

const subscriptionSchema = new mongoose.Schema(
  {
    isActive: { type: Boolean, default: false },
    frequency: {
      type: String,
      enum: ['daily', 'weekly', 'none'],
      default: 'none'
    },
    goal: {
      type: String,
      enum: ['acne', 'glow', 'detox', 'immunity', 'general-wellness', 'none'],
      default: 'none'
    }
  },
  { _id: false }
);

const userSchema = new mongoose.Schema(
  {
    name: {
      type: String,
      required: true,
      trim: true
    },
    email: {
      type: String,
      required: true,
      unique: true,
      lowercase: true,
      trim: true,
      match: /\S+@\S+\.\S+/
    },
    goal: {
      type: String,
      enum: ['acne', 'glow', 'detox', 'immunity', 'general-wellness'],
      default: 'general-wellness'
    },
    subscription: {
      type: subscriptionSchema,
      default: () => ({})
    }
  },
  { timestamps: true }
);

const User = mongoose.model('User', userSchema);

export default User;
