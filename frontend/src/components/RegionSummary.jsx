function RegionSummary({ data }) {

  return (
    <table border="1">
      <thead>
        <tr>
          <th>Region</th>
          <th>Total Revenue</th>
        </tr>
      </thead>

      <tbody>
        {data.map((r, index) => (
          <tr key={index}>
            <td>{r.region}</td>
            <td>{r.amount}</td>
          </tr>
        ))}
      </tbody>

    </table>
  );
}

export default RegionSummary;