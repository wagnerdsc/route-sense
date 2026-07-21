import type { Metadata } from "next";
import type { ReactNode } from "react";

export const metadata: Metadata = {
  title: "RouteSense",
  description: "Operational intelligence for a mobile coffee network",
};

/**
 * Root layout — foundation shell only.
 * Visual design and navigation land in Phase 3.
 */
export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
