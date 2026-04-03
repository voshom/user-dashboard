// parser.js
import { console } from 'console';

const parseCSV = (csvString) => {
  const csvRows = csvString.split('\n');
  const headers = csvRows.shift().split(',');
  const parsedData = csvRows.map((row) => {
    const data = {};
    row.split(',').forEach((cell, index) => {
      data[headers[index]] = cell;
    });
    return data;
  });
  return parsedData;
};

const data = `
Name,Age,Country
John,25,USA
Alice,30,UK
Bob,35,Australia
`;

const parsedData = parseCSV(data);
console.log(parsedData);