require "json"
require "pathname"
require "rubygems"
require "json_schemer"

profiles = [
  "specifications/agent-capability-contract/conformance/0.1.0/test-vectors.json",
  "specifications/workflow-interoperability/conformance/0.1.0/test-vectors.json",
  "specifications/mcp-integration-contract/conformance/0.1.0/test-vectors.json",
  "specifications/agent-identity-interoperability/conformance/0.1.0/test-vectors.json"
]

def read_json(path)
  JSON.parse(File.read(path, encoding: "utf-8"))
end

total = 0
failed = 0

profiles.each do |catalogue_path|
  catalogue = read_json(catalogue_path)
  schema_path = (Pathname.new(catalogue_path).dirname + catalogue.fetch("schema")).cleanpath.to_s
  schema = read_json(schema_path)
  unless schema.fetch("$schema") == "https://json-schema.org/draft/2020-12/schema" && schema.key?("$id")
    abort "Invalid Draft 2020-12 schema metadata: #{schema_path}"
  end

  schemer = JSONSchemer.schema(schema, meta_schema: JSONSchemer.draft202012, format: true)
  catalogue.fetch("vectors").each do |vector|
    total += 1
    actual_valid = schemer.valid?(vector.fetch("instance"))
    passed = actual_valid == vector.fetch("expectedValid")
    failed += 1 unless passed
    puts JSON.generate({
      profile: catalogue.fetch("profile"),
      id: vector.fetch("id"),
      expected_valid: vector.fetch("expectedValid"),
      actual_valid: actual_valid,
      passed: passed
    })
  end
end

puts JSON.generate({
  validator: "JSONSchemer",
  version: Gem.loaded_specs.fetch("json_schemer").version.to_s,
  runtime: "Ruby #{RUBY_VERSION}",
  dialect: "Draft 2020-12",
  format_assertion: "enabled",
  total: total,
  passed: total - failed,
  failed: failed
})
exit(failed.zero? ? 0 : 1)
