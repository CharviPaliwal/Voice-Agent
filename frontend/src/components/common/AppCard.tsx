import * as React from "react";
import { cva, type VariantProps } from "class-variance-authority";

import { cn } from "@/lib/utils";

const cardVariants = cva(
  [
    "rounded-3xl",
    "border",
    "border-slate-200/70",
    "bg-white/80",
    "backdrop-blur-md",
    "shadow-sm",
    "transition-all",
    "duration-300",
  ],
  {
    variants: {
      hover: {
        true: [
          "hover:-translate-y-1",
          "hover:shadow-xl",
          "hover:border-blue-200",
        ],
        false: "",
      },

      padding: {
        sm: "p-4",
        md: "p-6",
        lg: "p-8",
      },
    },

    defaultVariants: {
      hover: true,
      padding: "md",
    },
  }
);

interface AppCardProps
  extends React.HTMLAttributes<HTMLDivElement>,
    VariantProps<typeof cardVariants> {}

export default function AppCard({
  className,
  hover,
  padding,
  ...props
}: AppCardProps) {
  return (
    <div
      className={cn(
        cardVariants({
          hover,
          padding,
        }),
        className
      )}
      {...props}
    />
  );
}