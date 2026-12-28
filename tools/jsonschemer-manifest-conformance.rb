require "json"
require "digest"
require "rubygems"
require "json_schemer"

def read_json(path)
  JSON.parse(File.read(path, encoding: "utf-8"))
end

def git_blob_sha(path)
  content = File.binread(path)
  Digest::SHA1.hexdigest("blob #{content.bytesize}\0" + content)
end

catalogue_path = "specifications/digital-worker-manifest/conformance/0.1.0/test-vectors.json"
catalogue = read_json(catalogue_path)
schema_path = catalogue.fetch("schema").fetch("path")
schema = read_json(schema_path)

unless schema.fetch("$schema") == "https://json-schema.org/draft/2020-12/schema"
  abort "Schema dialect is not Draft 2020-12"
end

unless git_blob_sha(schema_path) == catalogue.fetch("schema").fetch("gitBlobSha")
  abort "Schema Git blob SHA does not match the published catalogue"
end

schemer = JSONSchemer.schema(
  schema,
  meta_schema: JSONSchemer.draft202012,
  format: true
)

results = catalogue.fetch("vectors").map do |vector|
  path = vector.fetch("path")
  actual_valid = schemer.valid?(read_json(path))
  blob_sha = git_blob_sha(path)
  blob_sha_matches = blob_sha == vector.fetch("gitBlobSha")
  passed = actual_valid == vector.fetch("expectedValid") && blob_sha_matches

  result = {
    id: vector.fetch("id"),
    expected_valid: vector.fetch("expectedValid"),
    actual_valid: actual_valid,
    blob_sha_matches: blob_sha_matches,
    passed: passed
  }

  warn JSON.pretty_generate(result) unless passed
  result
end

summary = {
  validator: "JSONSchemer",
  validator_version: Gem.loaded_specs.fetch("json_schemer").version.to_s,
  runtime: "Ruby #{RUBY_VERSION}",
  dialect: schema.fetch("$schema"),
  format_assertion: "enabled",
  total: results.length,
  passed: results.count { |result| result.fetch(:passed) },
  failed: results.count { |result| !result.fetch(:passed) },
  results: results
}

puts JSON.pretty_generate(summary)
exit(summary.fetch(:failed).zero? ? 0 : 1)
