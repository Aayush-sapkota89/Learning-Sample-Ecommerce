export interface Product {
  id: number;
  name: string;
  description: string;
  price: number;
  category: number;
  category_name: string;
  image_url: string;
  stock_quantity: number;
  is_active: boolean;
  is_in_stock: boolean;
  created_at: string;
  updated_at: string;
}

export interface Category {
  id: number;
  name: string;
  description: string;
  created_at: string;
}

export interface CartItem {
  product: Product;
  quantity: number;
}

export interface User {
  id: number;
  username: string;
  email: string;
  first_name: string;
  last_name: string;
  date_joined: string;
}

export interface Order {
  id: number;
  user: number;
  user_email: string;
  status: string;
  total_amount: number;
  shipping_address: string;
  items: OrderItem[];
  created_at: string;
  updated_at: string;
}

export interface OrderItem {
  id: number;
  product: Product;
  quantity: number;
  price: number;
  total_price: number;
}