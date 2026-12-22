@rust-example @blackbox
Feature: Rust example service
  As a platform engineer,
  I want to verify the service and its upstream
  in order to confirm the deployment is operational.

  Rule: Readiness reports whether the upstream dependency is available.

    Example: The service is ready when the upstream responds
      Given WireMock returns "available" for "/external/message"
      When I call the rust-example "/ready" endpoint
      Then the response status is 200
      And the JSON response field "status" is "ready"

    Example: The service is not ready when the upstream fails
      Given WireMock returns status 503 for "/external/message"
      When I call the rust-example "/ready" endpoint
      Then the response status is 503
      And the JSON response field "status" is "not ready"

  Rule: The service composes a local greeting with an upstream message.

    Example: Hello endpoint includes the upstream message
      Given WireMock returns "from wiremock" for "/external/message"
      When I call the rust-example "/hello" endpoint
      Then the response status is 200
      And the JSON response field "message" is "hello world"
      And the JSON response field "upstream_message" is "from wiremock"

