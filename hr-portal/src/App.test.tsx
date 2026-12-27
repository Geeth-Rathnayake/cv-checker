import { render, screen } from '@testing-library/react';
import { App } from './App';

describe('HR Portal placeholder', () => {
  it('renders the Phase 01 foundation heading', () => {
    render(<App />);
    expect(screen.getByRole('heading', { name: /HR Portal/i })).toBeInTheDocument();
  });
});
