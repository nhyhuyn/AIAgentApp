export const validateEmail = (email) => {
  if (!email) return "Email là bắt buộc";
  if (!/\S+@\S+\.\S+/.test(email)) return "Email không hợp lệ";
  return null;
};

export const validatePassword = (password) => {
  if (!password) return "Mật khẩu là bắt buộc";
  if (password.length < 6) return "Mật khẩu phải có ít nhất 6 ký tự";
  return null;
};

export const validateName = (name) => {
  if (!name) return "Họ tên là bắt buộc";
  return null;
};

export const validateConfirmPassword = (password, confirmPassword) => {
  if (password !== confirmPassword) return "Mật khẩu không khớp";
  return null;
};
