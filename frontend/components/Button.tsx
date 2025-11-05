import React from 'react';
import { TouchableOpacity, Text } from 'react-native';

type Props = {
  title: string;
  onPress?: () => void;
};

export function Button({ title, onPress }: Props) {
  return (
    <TouchableOpacity onPress={onPress}>
      <Text>{title}</Text>
    </TouchableOpacity>
  );
}
