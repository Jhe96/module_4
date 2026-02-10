/**
 * User type definition matching backend UserResponse schema
 */
export interface User {
  id: number;
  username: string;
  email: string;
  created_at: string;  // ISO 8601 string from API
  updated_at: string | null;
}

/**
 * User registration data (matches backend UserCreate)
 */
export interface UserCreateData {
  username: string;
  email: string;
  password: string;
}

/**
 * User login data (matches backend UserLogin)
 */
export interface UserLoginData {
  email_or_username: string;
  password: string;
}
