import { sum } from "../domain/sum";

interface TotalProps {
  readonly values: readonly number[];
}

export function Total({ values }: TotalProps): React.JSX.Element {
  return <p>Total: {sum(values)}</p>;
}
