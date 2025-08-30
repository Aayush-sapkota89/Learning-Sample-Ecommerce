import axios from 'axios';
import { Product, Category, User, Order } from '../types';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  withCredentials: true,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Products API
export const productsAPI = {
  getAll: () => api.get<Product[]>('/products/'),
  getById: (id: number) => api.get<Product>(`/products/${id}/`),
  getFeatured: () => api.get<Product[]>('/products/featured/'),
};

// Categories API
export const categoriesAPI = {
  getAll: () => api.get<Category[]>('/products/categories/'),
};

// Auth API
export const authAPI = {
  register: (userData: {
    username: string;
    email: string;
    password: string;
    password_confirm: string;
    first_name: string;
    last_name: string;
  }) => api.post('/accounts/register/', userData),
  
  login: (credentials: { username: string; password: string }) =>
    api.post('/accounts/login/', credentials),
  
  logout: () => api.post('/accounts/logout/'),
  
  getCurrentUser: () => api.get<User>('/accounts/me/'),
};

// Orders API
export const ordersAPI = {
  getAll: () => api.get<Order[]>('/orders/'),
  getById: (id: number) => api.get<Order>(`/orders/${id}/`),
  create: (orderData: {
    items: { product_id: number; quantity: number }[];
    shipping_address: string;
  }) => api.post('/orders/create/', orderData),
};

export default api;