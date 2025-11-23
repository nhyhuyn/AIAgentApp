import api from "./api";
import * as storage from "../utils/storage";

export const authService = {
  register: async (name, email, password) => {
    try {
      const response = await api.post("/auth/register", {
        name,
        email,
        password,
      });
      const { user, tokens } = response.data;
      await storage.saveTokens(tokens.access_token, tokens.refresh_token);
      await storage.saveUser(user);
      return { success: true, user, tokens };
    } catch (error) {
      return {
        success: false,
        error: error.response?.data?.detail || "Registration failed",
      };
    }
  },

  login: async (email, password) => {
    try {
      const response = await api.post("/auth/login", { email, password });
      const { user, tokens } = response.data;
      await storage.saveTokens(tokens.access_token, tokens.refresh_token);
      await storage.saveUser(user);
      return { success: true, user, tokens };
    } catch (error) {
      return {
        success: false,
        error: error.response?.data?.detail || "Login failed",
      };
    }
  },

  logout: async () => {
    try {
      const refreshToken = await storage.getRefreshToken();
      if (refreshToken)
        await api.post("/auth/logout", { refresh_token: refreshToken });
    } catch (error) {
      console.error("Logout error:", error);
    } finally {
      await storage.clearAll();
    }
    return { success: true };
  },

  getCurrentUser: async () => {
    try {
      const response = await api.get("/auth/me");
      return { success: true, user: response.data };
    } catch (error) {
      return { success: false, error: "Failed to get user" };
    }
  },

  checkAuth: async () => {
    const accessToken = await storage.getAccessToken();
    const user = await storage.getUser();
    if (accessToken && user) return { isAuthenticated: true, user };
    return { isAuthenticated: false, user: null };
  },
};
