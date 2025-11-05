import React from 'react';
import { render } from '@testing-library/react-native';
import App from '../App';

test('renders app title', () => {
  const { getByText } = render(<App />);
  expect(getByText('Blan App')).toBeTruthy();
});
