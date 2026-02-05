import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Backend API URL for server-side requests
  env: {
    NEXT_PUBLIC_API_URL: process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000",
  },
};

export default nextConfig;
