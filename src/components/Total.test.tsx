import { render, screen } from "@testing-library/react";

import { Total } from "./Total";

describe("Total", () => {
  it("renders the sum", () => {
    render(<Total values={[2, 3]} />);
    expect(screen.getByText("Total: 5")).toBeInTheDocument();
  });
});
