# Cloud Lab 7 Submission — API Gateway and DynamoDB

- **Student name:** Prave Vinuth
- **Student ID:** e20220507
- **Learner Lab user name:** voclabs/user5622990=PRAVE_VINUTH
- **AWS Region:** US East (N. Virginia), `us-east-1`
- **Date completed:** 29 November 2026

## Lab evidence

### DynamoDB table and items

The `Fruits` table contains two Apple items with different colors, along with a Lemon item.

![Fruits DynamoDB table](images/01-dynamodb-table.png)

![Items in the Fruits table](images/02-dynamodb-items.png)

### API Gateway resources and GET mapping template

The `FruitsAPI` API has a `GET` method and a `/fruit` resource with a `POST` method and a `/{name}` child resource. The GET mapping template passes the `name` path parameter and `color` query parameter as the DynamoDB key.

![API Gateway resources](images/03-api-resources.png)

![GET mapping template](images/04-get-mapping-template.png)

### POST and GET requests

![POST request](images/05-post-request.png)

![GET request](images/06-get-request.png)

### Deployed API stage

![Deployed API stage](images/07-stage.png)

## Questions

1. `Name` is the partition key and `Color` is the sort key, so DynamoDB identifies each item by the combined key `(Name, Color)`. `Apple / Red` and `Apple / Green` have the same partition key but different sort key values, making them distinct items.

2. The API's `GET` method is the HTTP method used by the client. The API Gateway integration calls DynamoDB's service API, which uses an HTTP `POST` request with a JSON body to specify the DynamoDB operation and its parameters. The backend request method can therefore be `POST` even when the client called `GET`.

3. A mapping template transforms the incoming API request into the JSON structure expected by the backend service. In this GET template, `TableName` is the literal value `Fruits`. The `Name` value comes from the `{name}` path parameter in `/fruit/{name}`, and the `Color` value comes from the `color` query-string parameter, such as `?color=Red`. The template marks both key values as DynamoDB strings with `S`.

4. Without `color`, the template still supplied the `Color` key, but its value was empty. DynamoDB does not accept an empty string as a key attribute value, so the request returned a validation error instead of the requested fruit. The CloudShell/API response showed the error about an `AttributeValue` for a key attribute containing an empty value.

5. One advantage is that API Gateway can call DynamoDB directly, so there is no server or Lambda function to deploy and maintain. One limit is that request and response handling is constrained to API Gateway's integration settings and mapping templates, which makes complex validation, conditional logic, and custom error handling less flexible than using application code.

## Code files

- [Populate the Fruits table](populate_table.py)
- [Add and retrieve a fruit through the API](add_fruit.py)
- [Retrieve a fruit through the API](get_fruit.py)

## Clean up

- [ ] API Gateway API deleted.
- [ ] DynamoDB `Fruits` table deleted.
