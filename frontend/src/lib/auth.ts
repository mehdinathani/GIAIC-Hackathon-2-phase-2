/**
 * Better Auth Server Configuration
 *
 * This module configures Better Auth for the Next.js frontend.
 */

import { betterAuth } from "better-auth";

export const auth = betterAuth({
  // Secret for signing JWTs - must match backend BETTER_AUTH_SECRET
  secret: process.env.BETTER_AUTH_SECRET!,

  // Session configuration
  session: {
    expiresIn: 60 * 60 * 24 * 7, // 7 days
    updateAge: 60 * 60 * 24, // Update every 24 hours
  },

  // Email/Password authentication
  emailAndPassword: {
    enabled: true,
    minPasswordLength: 8,
  },

  // User fields
  user: {
    additionalFields: {
      name: {
        type: "string",
        required: false,
      },
    },
  },
});

export type Session = typeof auth.$Infer.Session;
