import type { CardStatus } from "./badges";

/** Card is reachable by direct URL but omitted from browse, search, and inbound links. */
export function isDraftStatus(status: string): status is CardStatus {
  return status === "draft";
}

export function isDraftCard(card: { data: { status: string } }): boolean {
  return isDraftStatus(card.data.status);
}

export function isLinkableCard(card: { data: { status: string } }): boolean {
  return !isDraftCard(card);
}