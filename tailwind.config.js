import defaultTheme from 'tailwindcss/defaultTheme';
import forms from '@tailwindcss/forms';

/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./resources/**/*.blade.php",
    "./resources/**/*.js",
    "./app/Livewire/**/*.php",
  ],
  theme: {
    extend: {
      fontFamily: {
        sans: ['Poppins', 'sans-serif'],
      },
      colors: {
    wood: {
        50: '#f8f4ef',
        100: '#ede2d3',
        200: '#d7b48a',
        300: '#c58d54',
        400: '#9a6338',
        500: '#7a4d2b',
        600: '#5b3920',
        700: '#3e2817',
        800: '#24170d',
    }
} 
    },
  },
  plugins: [],
}
