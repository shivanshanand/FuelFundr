import jwt from "jsonwebtoken";

export const getAuthCookieOptions = () => {
  const isSecureContext =
    process.env.NODE_ENV === "production" ||
    (process.env.SERVER_URL || "").startsWith("https://");

  return {
    httpOnly: true,
    secure: isSecureContext,
    sameSite: isSecureContext ? "none" : "lax",
  };
};

const generateToken = (res, userId) => {
  const token = jwt.sign({ userId }, process.env.JWT_SECRET, {
    expiresIn: "7d",
  });

  res.cookie("token", token, {
    ...getAuthCookieOptions(),
    maxAge: 7 * 24 * 60 * 60 * 1000,
  });

  return token;
};

export default generateToken;
